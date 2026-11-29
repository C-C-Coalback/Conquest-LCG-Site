async def nocturne_ultima_storm_bolter(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == "1":
            player_being_hit = self.p1
        else:
            player_being_hit = self.p2
        origin_planet = og_pla
        origin_pos = og_pos
        if int(game_update_string[2]) == origin_planet:
            num, prev_def_planet, prev_def_pos = self.last_defender_position
            target_unit_pos = int(game_update_string[3])
            if target_unit_pos == prev_def_pos and int(num) == int(game_update_string[1]):
                await self.send_update_message("Can't select last defender")
            else:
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
                    self.queue_special_damage_begins_sound()
                    attack = primary_player.get_attack_given_pos(origin_planet, origin_pos)
                    player_being_hit.assign_damage_to_pos(origin_planet, target_unit_pos, attack,
                                                          by_enemy_unit=False)
                    self.delete_reaction()
