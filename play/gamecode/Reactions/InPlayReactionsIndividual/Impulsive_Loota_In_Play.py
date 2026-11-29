async def impulsive_loota_in_play(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card:
            if game_update_string[1] == primary_player.number:
                if primary_player.get_card_given_pos(planet_pos, unit_pos).actually_a_deepstrike:
                    if primary_player.get_card_given_pos(planet_pos, unit_pos).deepstrike_card_name \
                            == "Impulsive Loota":
                        cost = primary_player.get_deepstrike_value_given_pos(planet_pos, unit_pos)
                        if primary_player.spend_resources(cost):
                            last_el_index = primary_player.deepstrike_unit(planet_pos, unit_pos, in_play_card=True)
                            if last_el_index == -1:
                                await self.send_update_message(
                                    "Could not Deep Strike the Impulsive Loota! Cancelling...")
                                self.delete_reaction()
                            else:
                                reaction.chosen_first_card = True
                                reaction.misc_target_unit = (planet_pos, last_el_index)
                                await self.send_update_message("Please choose the card to attach.")
                        else:
                            await self.send_update_message(
                                "Could not pay the cost for the Impulsive Loota! Cancelling...")
