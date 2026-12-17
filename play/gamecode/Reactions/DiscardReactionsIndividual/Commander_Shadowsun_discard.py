async def commander_shadowsun_discard(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if (card.get_card_type() == "Attachment" and card.get_faction() == "Tau" and card.get_cost() < 3) or \
                card.get_name() == "Shadowsun's Stealth Cadre":
            self.location_attachment_discard_shadowsun = pos_discard
            primary_player.aiming_reticle_coords_discard = pos_discard
            self.reactions_needing_resolving[0].chosen_first_card = True
