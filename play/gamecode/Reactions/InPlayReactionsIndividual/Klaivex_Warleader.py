async def klaivex_warleader(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        att_num, att_pla, att_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
        if att_pla == planet_pos:
            if game_update_string[1] == "1":
                player_being_hit = self.p1
            else:
                player_being_hit = self.p2
            if player_being_hit.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
                if player_being_hit.get_damage_given_pos(planet_pos, unit_pos) > 0:
                    can_continue = True
                    if player_being_hit.number == secondary_player.number:
                        can_continue = True
                        possible_interrupts = []
                        if player_owning_card.name_player == primary_player.name_player:
                            possible_interrupts = secondary_player.intercept_check()
                        if player_owning_card.name_player == secondary_player.name_player:
                            possible_interrupts = secondary_player.interrupt_cancel_target_check(
                                planet_pos, unit_pos, intercept_possible=True)
                            if secondary_player.get_immune_to_enemy_card_abilities(planet_pos, unit_pos):
                                can_continue = False
                                await self.send_update_message("Immune to enemy card abilities.")
                        if possible_interrupts and can_continue:
                            can_continue = False
                            await self.send_update_message("Some sort of interrupt may be used.")
                            self.choices_available = possible_interrupts
                            self.choices_available.insert(0, "No Interrupt")
                            self.name_player_making_choices = secondary_player.name_player
                            self.choice_context = "Interrupt Effect?"
                            self.nullified_card_name = current_reaction
                            self.cost_card_nullified = 0
                            self.nullify_string = "/".join(game_update_string)
                            self.first_player_nullified = primary_player.name_player
                            self.nullify_context = "Reaction"
                    if can_continue:
                        if player_being_hit.name_player == secondary_player.name_player:
                            if secondary_player.get_ability_given_pos(
                                    planet_pos, unit_pos) == "Flayed Ones Revenants":
                                self.create_reaction("Flayed Ones Revenants", secondary_player.name_player,
                                                     (int(secondary_player.number), planet_pos, -1))
                        player_being_hit.destroy_card_in_play(planet_pos, unit_pos)
                        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                        self.delete_reaction()
                else:
                    await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                      current_reaction + " can only target damaged units.")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target army units.")
