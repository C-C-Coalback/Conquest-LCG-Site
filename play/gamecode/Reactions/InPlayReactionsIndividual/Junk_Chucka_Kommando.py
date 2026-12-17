async def junk_chucka_kommando(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if reaction.chosen_first_card:
            og_pla, og_pos, og_attachment = reaction.misc_target_attachment
            if og_pla == planet_pos:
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
                    attachment = primary_player.get_card_given_pos(og_pla, og_pos).get_attachments()[og_attachment]
                    owner_attachment = attachment.name_owner
                    not_own_attachment = False
                    if owner_attachment != player_owning_card.name_player:
                        not_own_attachment = True
                    if player_owning_card.attach_card(attachment, planet_pos, unit_pos,
                                                      not_own_attachment=not_own_attachment,
                                                      relic_check_allowed=False):
                        del primary_player.get_card_given_pos(og_pla, og_pos).get_attachments()[og_attachment]
                        primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                        self.queue_special_damage_begins_sound()
                        player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 2, rickety_warbuggy=True)
                        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                        self.delete_reaction()
