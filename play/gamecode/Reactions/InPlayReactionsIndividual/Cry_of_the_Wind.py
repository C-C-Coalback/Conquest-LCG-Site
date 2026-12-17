async def cry_of_the_wind(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card:
            if player_owning_card.get_card_given_pos(planet_pos, unit_pos).valid_target_ashen_banner:
                reaction.misc_target_unit = (planet_pos, unit_pos)
                player_owning_card.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                reaction.chosen_first_card = True
                reaction.misc_target_player = player_owning_card.name_player
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " cannot target that unit.")
