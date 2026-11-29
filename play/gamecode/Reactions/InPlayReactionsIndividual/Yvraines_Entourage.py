async def yvraines_entourage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            if planet_pos == og_pla:
                if not reaction.chosen_first_card:
                    player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos)
                    reaction.chosen_first_card = True
                    reaction.misc_misc = (int(player_owning_card.get_number()), planet_pos, unit_pos)
                else:
                    og_num, og_pla, og_pos = reaction.misc_misc
                    temp_player = self.p1
                    if og_num == 2:
                        temp_player = self.p2
                    attack_first = temp_player.get_card_given_pos(og_pla, og_pos).attack
                    attack_second = player_owning_card.get_card_given_pos(planet_pos, unit_pos).attack
                    temp_player.get_card_given_pos(og_pla, og_pos).attack = attack_second
                    player_owning_card.get_card_given_pos(planet_pos, unit_pos).attack = attack_first
                    temp_player.reset_all_aiming_reticles_play_hq()
                    card_name_1 = temp_player.get_name_given_pos(og_pla, og_pos)
                    card_name_2 = player_owning_card.get_name_given_pos(planet_pos, unit_pos)
                    await self.send_update_message(card_name_1 + " and " + card_name_2 + " swapped printed ATK!")
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", current_reaction + " can only target army units.")
