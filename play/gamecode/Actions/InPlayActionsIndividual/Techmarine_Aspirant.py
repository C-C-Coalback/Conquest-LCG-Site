async def techmarine_aspirant(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.number:
        if planet_pos == self.action_object.misc_target_planet and not primary_player.get_ready_given_pos(planet_pos, unit_pos):
            if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                og_pla, og_pos = self.action_object.position_of_actioned_card
                techmarine_id = primary_player.get_card_given_pos(og_pla, og_pos).card_id
                if techmarine_id not in primary_player.get_card_given_pos(planet_pos, unit_pos).used_techmarine_ids:
                    primary_player.get_card_given_pos(planet_pos, unit_pos).used_techmarine_ids.append(techmarine_id)
                    primary_player.spend_resources(1)
                    primary_player.ready_given_pos(planet_pos, unit_pos)
                    primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                    if secondary_player.search_card_at_planet(og_pla, "The Mask of Jain Zar"):
                        self.create_reaction("The Mask of Jain Zar", secondary_player.name_player,
                                             (int(primary_player.number), planet_pos, unit_pos))
                    self.action_cleanup()
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is not an Elite unit.")
