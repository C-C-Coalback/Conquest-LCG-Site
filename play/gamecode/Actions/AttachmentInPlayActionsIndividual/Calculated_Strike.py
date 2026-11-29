async def calculated_strike(self, name, game_update_string, primary_player, secondary_player, player_owning_card, other_player, card_chosen, planet_pos, unit_pos, attachment_pos):
    if player_owning_card.get_card_given_pos(planet_pos, unit_pos).get_attachments()[attachment_pos].get_limited():
        player_owning_card.destroy_attachment_from_pos(planet_pos, unit_pos, attachment_pos)
        primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
        primary_player.aiming_reticle_coords_hand = None
        self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not Limited.")

